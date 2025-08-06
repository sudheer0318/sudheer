import { connect, signers, hash } from '@hyperledger/fabric-gateway';
import * as grpc from '@grpc/grpc-js';
import fs from 'fs';
import express from 'express';

const app = express();
app.use(express.json());

async function setupGateway() {
  const cert = fs.readFileSync('../test-network/organizations/peerOrganizations/org1.example.com/users/Admin@org1.example.com/msp/signcerts/cert.pem');
  const key = fs.readFileSync('../test-network/organizations/peerOrganizations/org1.example.com/users/Admin@org1.example.com/msp/keystore/key.pem');
  const tlsCert = fs.readFileSync('../test-network/organizations/peerOrganizations/org1.example.com/peers/peer0.org1.example.com/tls/ca.crt');

  const identity = { mspId: 'Org1MSP', credentials: cert };
  const signer = signers.newPrivateKeySigner(key);

  const client = new grpc.Client('localhost:7051', grpc.credentials.createSsl(tlsCert));
  return connect({ identity, signer, hash: hash.sha256, client });
}

let contract;
setupGateway().then(gateway => {
  const network = gateway.getNetwork('mychannel');
  contract = network.getContract('basic');
});

// CRUD routes
app.post('/asset', async (req, res) => {
  const a = req.body;
  await contract.submitTransaction('CreateAsset', JSON.stringify(a));
  res.send({ success: true });
});

app.get('/asset/:id', async (req, res) => {
  const result = await contract.evaluateTransaction('ReadAsset', req.params.id);
  res.json(JSON.parse(result.toString()));
});

app.put('/asset', async (req, res) => {
  const a = req.body;
  await contract.submitTransaction('UpdateAsset', JSON.stringify(a));
  res.send({ success: true });
});

app.get('/asset/:id/history', async (req, res) => {
  const result = await contract.evaluateTransaction('GetAssetHistory', req.params.id);
  res.json(JSON.parse(result.toString()));
});

app.listen(3000, () => console.log('API running on port 3000'));

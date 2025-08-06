package main

import (
  "fmt"
  "github.com/hyperledger/fabric-contract-api-go/contractapi"
)

type Asset struct {
  ID          string  `json:"ID"`
  DealerID    string  `json:"DealerID"`
  MSISDN      string  `json:"MSISDN"`
  MPIN        string  `json:"MPIN"`
  Balance     float64 `json:"Balance"`
  Status      string  `json:"Status"`
  TransAmount float64 `json:"TransAmount"`
  TransType   string  `json:"TransType"`
  Remarks     string  `json:"Remarks"`
}

type SmartContract struct {
  contractapi.Contract
}

func (s *SmartContract) InitLedger(ctx contractapi.TransactionContextInterface) error {
  return nil
}

func (s *SmartContract) CreateAsset(ctx contractapi.TransactionContextInterface, a Asset) error {
  exists, _ := ctx.GetStub().GetState(a.ID)
  if exists != nil {
    return fmt.Errorf("asset %s exists", a.ID)
  }
  assetJSON, _ := json.Marshal(a)
  return ctx.GetStub().PutState(a.ID, assetJSON)
}

func (s *SmartContract) ReadAsset(ctx contractapi.TransactionContextInterface, id string) (*Asset, error) {
  data, err := ctx.GetStub().GetState(id)
  if err != nil || data == nil {
    return nil, fmt.Errorf("asset %s not found", id)
  }
  var a Asset
  json.Unmarshal(data, &a)
  return &a, nil
}

func (s *SmartContract) UpdateAsset(ctx contractapi.TransactionContextInterface, a Asset) error {
  _, err := s.ReadAsset(ctx, a.ID)
  if err != nil {
    return err
  }
  j, _ := json.Marshal(a)
  return ctx.GetStub().PutState(a.ID, j)
}

func (s *SmartContract) GetAssetHistory(ctx contractapi.TransactionContextInterface, id string) ([]*Asset, error) {
  results, err := ctx.GetStub().GetHistoryForKey(id)
  if err != nil {
    return nil, err
  }
  var history []*Asset
  for results.HasNext() {
    r, _ := results.Next()
    var a Asset
    json.Unmarshal(r.Value, &a)
    history = append(history, &a)
  }
  return history, nil
}

func main() {
  cc := new(SmartContract)
  chaincode, err := contractapi.NewChaincode(cc)
  if err != nil {
    panic(err.Error())
  }
  chaincode.Start()
}

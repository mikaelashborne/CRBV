package main

import (
	"fmt"
	"math"
)

type Asset struct {
	Name  string
	Value float64
}

func calculateBrandValuation(assets []Asset, multiplier float64) float64 {
	total := 0.0
	for _, asset := range assets {
		total += asset.Value
	}
	return total * multiplier
}

func main() {
	assets := []Asset{
		{"Trademarks", 4500000.00},
		{"Domain Assets", 850000.00},
		{"IP Rights", 12000000.00},
	}
	val := calculateBrandValuation(assets, 1.45)
	fmt.Printf("Initial valuation: $%0.2f\n", val)
}

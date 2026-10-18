# Parameter

One published value that a model or a source term takes: a CNOSSOS-EU coefficient, an EMEP/EEA emission factor, a WHO HEAT relative risk. Each node holds the value in the unit its source states, says how it is given (`distribution`) and where it comes from (`basis`), and cites its source by link. The formulation on the model, or the description on the source term, stays the prose of record; a parameter node is that prose's value made checkable. Values that no source states, and values this corpus computes, are not parameters.

Class definition: [parameter.ont.yml](../parameter.ont.yml).

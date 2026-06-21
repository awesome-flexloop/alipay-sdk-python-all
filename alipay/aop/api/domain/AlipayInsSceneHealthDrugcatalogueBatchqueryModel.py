#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DrugDTO import DrugDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneHealthDrugcatalogueBatchqueryModel(AlipayModel):
    ant_ser_contract_no: Optional[str] = None
    disease_name_list: Optional[str] = None
    emergency: Optional[str] = None
    general_name_list: Optional[str] = None
    item_name_list: Optional[str] = None
    pre_select_drug_list: Optional[List[DrugDTO]] = None

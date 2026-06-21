#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoadInfoNode import LoadInfoNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyPredictSubmitModel(AlipayModel):
    data_type: Optional[str] = None
    out_resource_id: Optional[str] = None
    predict_date: Optional[str] = None
    predict_load_list: Optional[List[LoadInfoNode]] = None
    predict_timespan: Optional[str] = None
    product_agreement_code: Optional[str] = None

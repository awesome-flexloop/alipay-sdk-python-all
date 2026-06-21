#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClaimStrategy import ClaimStrategy
from alipay.aop.api.domain.InsOrderInfo import InsOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneApplicationOrderapplyCreateModel(AlipayModel):
    biz_data: Optional[str] = None
    claim_strategy_list: Optional[List[ClaimStrategy]] = None
    havana_id: Optional[str] = None
    order_info: Optional[InsOrderInfo] = None
    out_biz_no: Optional[str] = None
    policy_no: Optional[str] = None
    prod_code: Optional[str] = None

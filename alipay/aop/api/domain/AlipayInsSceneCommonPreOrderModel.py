#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenPreOrderBizData import InsOpenPreOrderBizData
from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCommonPreOrderModel(AlipayModel):
    auto_renewal: Optional[str] = None
    biz_data: Optional[InsOpenPreOrderBizData] = None
    holder_user: Optional[InsOpenUserDTO] = None
    insured_user: Optional[InsOpenUserDTO] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    quote_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    user_client: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditInfoDTO import CreditInfoDTO
from alipay.aop.api.domain.MiniOrderDetailDTO import MiniOrderDetailDTO
from alipay.aop.api.domain.StagePayPlanDTO import StagePayPlanDTO
from alipay.aop.api.domain.SubMerchantDTO import SubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppOrderCreateModel(AlipayModel):
    credit_info: Optional[CreditInfoDTO] = None
    merchant_biz_type: Optional[str] = None
    order_detail: Optional[MiniOrderDetailDTO] = None
    out_order_id: Optional[str] = None
    path: Optional[str] = None
    seller_id: Optional[str] = None
    service_type: Optional[str] = None
    stage_pay_plans: Optional[StagePayPlanDTO] = None
    sub_merchant: Optional[SubMerchantDTO] = None
    title: Optional[str] = None

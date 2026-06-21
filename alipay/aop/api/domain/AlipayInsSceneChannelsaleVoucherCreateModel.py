#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenVoucherBizDataDTO import InsOpenVoucherBizDataDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneChannelsaleVoucherCreateModel(AlipayModel):
    biz_data: Optional[InsOpenVoucherBizDataDTO] = None
    channel_merchant_id: Optional[str] = None
    channel_merchant_type: Optional[str] = None
    operator_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    phone: Optional[str] = None
    product_plan_id: Optional[str] = None
    purchase_merchant_id: Optional[str] = None
    registered_subject_id: Optional[str] = None
    send_type: Optional[str] = None

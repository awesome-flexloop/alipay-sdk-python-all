#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WithholdingDetail import WithholdingDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTradeOrderCreateModel(AlipayModel):
    describe: Optional[str] = None
    discountable_amount: Optional[str] = None
    goods_name: Optional[str] = None
    merchant_biz_type: Optional[str] = None
    notify: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_sub_biz_no: Optional[str] = None
    partner_unique_code: Optional[str] = None
    portable: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    smid: Optional[str] = None
    sub_merchant_name: Optional[str] = None
    sub_merchant_service_description: Optional[str] = None
    sub_merchant_service_name: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
    user_id: Optional[str] = None
    withholding_agreement_no: Optional[str] = None
    withholding_detail: Optional[WithholdingDetail] = None

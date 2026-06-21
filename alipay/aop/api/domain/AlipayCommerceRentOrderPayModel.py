#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentPayExtendParamsDTO import RentPayExtendParamsDTO
from alipay.aop.api.domain.RentPayItemDTO import RentPayItemDTO
from alipay.aop.api.domain.RentSubMerchantDTO import RentSubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderPayModel(AlipayModel):
    aftersale_id: Optional[str] = None
    extend_params: Optional[RentPayExtendParamsDTO] = None
    order_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_items: Optional[List[RentPayItemDTO]] = None
    pay_method: Optional[str] = None
    pay_notify_url: Optional[str] = None
    pay_timeout_express: Optional[str] = None
    reason_code: Optional[str] = None
    reason_desc: Optional[str] = None
    sub_merchant: Optional[RentSubMerchantDTO] = None

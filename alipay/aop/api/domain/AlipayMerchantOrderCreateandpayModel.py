#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsInformation import GoodsInformation
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.PaymentInformation import PaymentInformation
from alipay.aop.api.domain.PriceInformation import PriceInformation
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderCreateandpayModel(AlipayModel):
    biz_scene: Optional[str] = None
    buyer: Optional[UserIdentity] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    goods_infos: Optional[List[GoodsInformation]] = None
    order_amount: Optional[List[PriceInformation]] = None
    out_biz_no: Optional[str] = None
    payment_request: Optional[List[PaymentInformation]] = None
    seller: Optional[UserIdentity] = None
    service_type: Optional[str] = None

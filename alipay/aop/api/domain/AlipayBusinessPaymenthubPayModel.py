#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsDetailInfo import GoodsDetailInfo
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.domain.UserIdentityExt import UserIdentityExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessPaymenthubPayModel(AlipayModel):
    channel: Optional[str] = None
    goods_infos: Optional[List[GoodsDetailInfo]] = None
    is_async_pay: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_mode: Optional[str] = None
    pay_request_no: Optional[str] = None
    pay_terminal: Optional[str] = None
    payee: Optional[UserIdentity] = None
    payee_ext: Optional[UserIdentityExt] = None
    payer: Optional[UserIdentity] = None
    payer_ext: Optional[UserIdentityExt] = None
    remark: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinExtParams import FinExtParams
from alipay.aop.api.domain.GoodsDetailInfo import GoodsDetailInfo
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.domain.UserIdentityExt import UserIdentityExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HuanxuTradeOrderPayModel(AlipayModel):
    channel: Optional[str] = None
    ext_params: Optional[FinExtParams] = None
    goods_infos: Optional[GoodsDetailInfo] = None
    is_async_pay: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_entity_mode: Optional[str] = None
    pay_mode: Optional[str] = None
    pay_request_no: Optional[str] = None
    pay_terminal: Optional[str] = None
    payee: Optional[UserIdentity] = None
    payee_ext: Optional[UserIdentityExt] = None
    payer: Optional[UserIdentity] = None
    payer_ext: Optional[UserIdentityExt] = None
    remark: Optional[str] = None

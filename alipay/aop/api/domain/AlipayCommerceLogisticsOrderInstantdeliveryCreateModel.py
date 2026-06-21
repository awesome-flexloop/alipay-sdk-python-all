#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerNotifyIstd import ConsumerNotifyIstd
from alipay.aop.api.domain.GoodsDetailIstd import GoodsDetailIstd
from alipay.aop.api.domain.GoodsInfoIstd import GoodsInfoIstd
from alipay.aop.api.domain.OrderExtIstd import OrderExtIstd
from alipay.aop.api.domain.ReceiverIstd import ReceiverIstd
from alipay.aop.api.domain.SenderIstd import SenderIstd
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsOrderInstantdeliveryCreateModel(AlipayModel):
    consumer_id: Optional[str] = None
    consumer_notify: Optional[ConsumerNotifyIstd] = None
    consumer_source: Optional[str] = None
    goods_details: Optional[List[GoodsDetailIstd]] = None
    goods_info: Optional[GoodsInfoIstd] = None
    logistics_code: Optional[str] = None
    logistics_token: Optional[str] = None
    open_id: Optional[str] = None
    order_ext_istd: Optional[OrderExtIstd] = None
    out_order_no: Optional[str] = None
    receiver: Optional[ReceiverIstd] = None
    sender: Optional[SenderIstd] = None
    shop_no: Optional[str] = None

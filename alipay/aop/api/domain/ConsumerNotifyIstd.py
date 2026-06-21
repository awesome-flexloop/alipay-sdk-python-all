#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerNotifyIstd(AlipayModel):
    goods_count: Optional[str] = None
    goods_img: Optional[str] = None
    goods_name: Optional[str] = None
    merchant_mobile: Optional[str] = None
    merchant_name: Optional[str] = None
    tiny_app_id: Optional[str] = None
    tiny_app_url: Optional[str] = None

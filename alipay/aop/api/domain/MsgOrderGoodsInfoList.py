#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgOrderGoodsInfoList(AlipayModel):
    desc: Optional[str] = None
    ext_info: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_pic: Optional[str] = None

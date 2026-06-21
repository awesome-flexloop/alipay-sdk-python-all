#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlgorithmGoodsInfo(AlipayModel):
    algorithm_goods_id: Optional[str] = None
    gif_file_id: Optional[str] = None
    pic_file_id: Optional[str] = None
    three_dimension: Optional[str] = None
    thumbnails: Optional[str] = None

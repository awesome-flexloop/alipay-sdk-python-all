#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WidgetGoodsInfo import WidgetGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniWidgetGoodsUploadModel(AlipayModel):
    goods_list: Optional[List[WidgetGoodsInfo]] = None
    mini_app_id: Optional[str] = None
    pid: Optional[str] = None

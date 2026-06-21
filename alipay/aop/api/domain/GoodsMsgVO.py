#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CustomGoodsVO import CustomGoodsVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsMsgVO(AlipayModel):
    activity_id: Optional[str] = None
    custom_goods_list: Optional[List[CustomGoodsVO]] = None
    desc: Optional[str] = None
    goods_item_id: Optional[str] = None
    goods_item_id_list: Optional[str] = None
    goods_source: Optional[str] = None
    multi_goods: Optional[str] = None
    related_app_id: Optional[str] = None
    title: Optional[str] = None

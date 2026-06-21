#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.domain.GolGoodsExtParam import GolGoodsExtParam
from alipay.aop.api.domain.GoodsSalesVolume import GoodsSalesVolume
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelGoodsSyncModel(AlipayModel):
    cover: Optional[str] = None
    external_link_url: Optional[str] = None
    gol_goods_ext_param: Optional[GolGoodsExtParam] = None
    goods_category: Optional[str] = None
    goods_name: Optional[str] = None
    goods_tags: Optional[str] = None
    inventory_sync: Optional[str] = None
    original_price: Optional[Amount] = None
    out_goods_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    out_shop_ids: Optional[str] = None
    price: Optional[Amount] = None
    recommend: Optional[str] = None
    sale_end_time: Optional[str] = None
    sale_start_time: Optional[str] = None
    sales_volume: Optional[GoodsSalesVolume] = None
    scenarios: Optional[str] = None
    status: Optional[str] = None

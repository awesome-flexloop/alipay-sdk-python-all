#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemAttrDto import ItemAttrDto
from alipay.aop.api.domain.ItemCategoryDto import ItemCategoryDto
from alipay.aop.api.domain.ItemDescInfoDto import ItemDescInfoDto
from alipay.aop.api.domain.ItemSkuDto import ItemSkuDto
from alipay.aop.api.domain.LandingTypeDto import LandingTypeDto
from alipay.aop.api.domain.SellsInfo import SellsInfo
from alipay.aop.api.domain.VideoInfo import VideoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceProductAppCreateormodifyModel(AlipayModel):
    attrs: Optional[List[ItemAttrDto]] = None
    barcode: Optional[str] = None
    biz_token: Optional[str] = None
    category: Optional[ItemCategoryDto] = None
    desc: Optional[str] = None
    desc_info: Optional[ItemDescInfoDto] = None
    direct_path: Optional[str] = None
    entity_type: Optional[str] = None
    head_img: Optional[str] = None
    image_list: Optional[str] = None
    item_sub_type: Optional[str] = None
    landing: Optional[List[LandingTypeDto]] = None
    original_price: Optional[str] = None
    out_item_id: Optional[str] = None
    out_source: Optional[str] = None
    owner_oid: Optional[str] = None
    owner_pid: Optional[str] = None
    path: Optional[str] = None
    price_unit: Optional[str] = None
    principal_tag: Optional[str] = None
    prod_app_id: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    sells_info: Optional[SellsInfo] = None
    skus: Optional[List[ItemSkuDto]] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
    video_list: Optional[List[VideoInfo]] = None

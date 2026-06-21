#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.domain.GuideInfoVO import GuideInfoVO
from alipay.aop.api.domain.LocalItemSkuCreateVO import LocalItemSkuCreateVO
from alipay.aop.api.domain.PhoneStructVO import PhoneStructVO
from alipay.aop.api.domain.TimeRangeStructVO import TimeRangeStructVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemCreateModel(AlipayModel):
    a_store_id: Optional[str] = None
    attrs: Optional[List[AppItemAttrVO]] = None
    auto_marketing_delivery: Optional[str] = None
    category_id: Optional[str] = None
    customer_service_mobile: Optional[PhoneStructVO] = None
    guide_info: Optional[List[GuideInfoVO]] = None
    head_img: Optional[str] = None
    image_list: Optional[str] = None
    item_details_page_model: Optional[str] = None
    item_type: Optional[str] = None
    merchant_name: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[LocalItemSkuCreateVO]] = None
    sold_time: Optional[TimeRangeStructVO] = None
    spu_id: Optional[str] = None
    title: Optional[str] = None

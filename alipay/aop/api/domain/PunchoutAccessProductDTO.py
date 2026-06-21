#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PunchoutAccessProductAttrValueDto import PunchoutAccessProductAttrValueDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PunchoutAccessProductDTO(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    buyer_work_no: Optional[str] = None
    catalog_category_id: Optional[str] = None
    category_code: Optional[str] = None
    category_id: Optional[str] = None
    category_use_id: Optional[str] = None
    data_source: Optional[str] = None
    front_category_id: Optional[str] = None
    img_storage_type: Optional[str] = None
    img_url_list: Optional[str] = None
    mall_url: Optional[str] = None
    order_type: Optional[str] = None
    product_attr_value_list: Optional[List[PunchoutAccessProductAttrValueDto]] = None
    product_desc: Optional[str] = None
    product_name: Optional[str] = None
    purchase_channel: Optional[str] = None
    recommendation: Optional[str] = None
    source_category_id: Optional[str] = None
    source_category_name: Optional[str] = None
    source_info: Optional[str] = None
    source_type: Optional[str] = None
    source_value: Optional[str] = None
    tenant_id: Optional[str] = None
    unit: Optional[str] = None

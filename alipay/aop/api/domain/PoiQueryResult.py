#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StructureBrandInfo import StructureBrandInfo
from alipay.aop.api.domain.StructureServiceInfo import StructureServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoiQueryResult(AlipayModel):
    address: Optional[str] = None
    address_en: Optional[str] = None
    address_local: Optional[str] = None
    alternative_phone: Optional[str] = None
    bios: Optional[str] = None
    brand_info: Optional[StructureBrandInfo] = None
    business_hour: Optional[str] = None
    category: Optional[str] = None
    city: Optional[str] = None
    commercial_circle: Optional[str] = None
    consumption: Optional[str] = None
    country_code: Optional[str] = None
    country_name: Optional[str] = None
    description: Optional[str] = None
    extend_map: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    lat: Optional[str] = None
    lng: Optional[str] = None
    local_language: Optional[str] = None
    local_name: Optional[str] = None
    main_phone: Optional[str] = None
    name: Optional[str] = None
    name_alias: Optional[str] = None
    name_en: Optional[str] = None
    offline_reason_detail: Optional[str] = None
    open_status: Optional[str] = None
    open_time: Optional[str] = None
    operator_type: Optional[str] = None
    photo_urls: Optional[str] = None
    poi_id: Optional[str] = None
    postal_code: Optional[str] = None
    province: Optional[str] = None
    recommend_infos: Optional[str] = None
    seller_id: Optional[str] = None
    service_info: Optional[StructureServiceInfo] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    source_biz_id: Optional[str] = None
    store_id: Optional[str] = None
    sub_seller_id: Optional[str] = None
    telephone: Optional[str] = None
    transport: Optional[str] = None
    type: Optional[str] = None
    video_url: Optional[str] = None
    web_site_url: Optional[str] = None

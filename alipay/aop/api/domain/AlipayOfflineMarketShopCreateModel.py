#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketShopCreateModel(AlipayModel):
    address: Optional[str] = None
    audit_images: Optional[str] = None
    auth_letter: Optional[str] = None
    biz_version: Optional[str] = None
    box: Optional[str] = None
    branch_shop_name: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    business_certificate: Optional[str] = None
    business_certificate_expires: Optional[str] = None
    business_time: Optional[str] = None
    category_id: Optional[str] = None
    city_code: Optional[str] = None
    contact_number: Optional[str] = None
    creator: Optional[str] = None
    district_code: Optional[str] = None
    enterprise_logon_id: Optional[str] = None
    enterprise_name: Optional[str] = None
    implement_id: Optional[str] = None
    is_operating_online: Optional[str] = None
    isv_uid: Optional[str] = None
    latitude: Optional[str] = None
    leads_id: Optional[str] = None
    licence: Optional[str] = None
    licence_code: Optional[str] = None
    licence_expires: Optional[str] = None
    licence_name: Optional[str] = None
    longitude: Optional[str] = None
    main_image: Optional[str] = None
    main_shop_name: Optional[str] = None
    no_smoking: Optional[str] = None
    notify_mobile: Optional[str] = None
    online_image: Optional[str] = None
    online_url: Optional[str] = None
    op_role: Optional[str] = None
    operate_notify_url: Optional[str] = None
    other_authorization: Optional[str] = None
    parking: Optional[str] = None
    partner_id: Optional[str] = None
    pay_type: Optional[str] = None
    province_code: Optional[str] = None
    ref_apply_id: Optional[str] = None
    request_id: Optional[str] = None
    store_id: Optional[str] = None
    value_added: Optional[str] = None
    version: Optional[str] = None
    wifi: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicLifeaccountCreateModel(AlipayModel):
    agreement: Optional[str] = None
    background: Optional[str] = None
    biz_license_no: Optional[str] = None
    brand_authorization: Optional[str] = None
    brief_introduction: Optional[str] = None
    business_license: Optional[str] = None
    category_id: Optional[str] = None
    contact_email: Optional[str] = None
    contact_name: Optional[str] = None
    contact_tel: Optional[str] = None
    customer_tel: Optional[str] = None
    logo: Optional[str] = None
    menu_info: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    platform_account_id: Optional[str] = None
    platform_unique_id: Optional[str] = None
    user_id: Optional[str] = None

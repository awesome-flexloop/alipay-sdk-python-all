#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappCreateModel(AlipayModel):
    app_category_ids: Optional[str] = None
    app_desc: Optional[str] = None
    app_english_name: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_origin: Optional[str] = None
    app_slogan: Optional[str] = None
    app_sub_type: Optional[str] = None
    app_type: Optional[str] = None
    isv_app_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_category_ids: Optional[str] = None
    pid: Optional[str] = None
    service_email: Optional[str] = None
    service_phone: Optional[str] = None

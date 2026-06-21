#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MorphoCreateApp(AlipayModel):
    app_category_ids: Optional[str] = None
    app_desc: Optional[str] = None
    app_english_name: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_slogan: Optional[str] = None
    biz_type: Optional[str] = None
    dev_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    service_phone: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None

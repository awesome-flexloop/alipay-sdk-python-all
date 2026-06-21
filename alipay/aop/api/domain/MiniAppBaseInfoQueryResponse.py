#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppBaseInfoQueryResponse(AlipayModel):
    app_alias_name: Optional[str] = None
    app_desc: Optional[str] = None
    app_english_name: Optional[str] = None
    app_key: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_slogan: Optional[str] = None
    app_sub_type: Optional[str] = None
    dev_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    mini_app_id: Optional[str] = None
    origin: Optional[str] = None
    status: Optional[str] = None

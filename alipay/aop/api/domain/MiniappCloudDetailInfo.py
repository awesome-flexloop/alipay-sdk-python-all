#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniappCloudDetailInfo(AlipayModel):
    app_desc: Optional[str] = None
    app_english_name: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_slogan: Optional[str] = None
    category_names: Optional[str] = None
    create_time: Optional[str] = None
    mini_appid: Optional[str] = None

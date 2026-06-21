#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WidgetActivityInfo(AlipayModel):
    activity_click_url: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_picture_urls: Optional[str] = None

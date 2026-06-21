#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceHellobikeSiteSubmitModel(AlipayModel):
    app_version: Optional[str] = None
    city: Optional[str] = None
    end_date: Optional[str] = None
    exc_fence: Optional[str] = None
    exc_poi: Optional[str] = None
    ext_param: Optional[str] = None
    fence: Optional[str] = None
    num: Optional[str] = None
    rec_poi: Optional[str] = None
    size: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasBcmPageparamQueryModel(AlipayModel):
    city_name: Optional[str] = None
    groovy_code: Optional[str] = None
    page_stage: Optional[str] = None
    prov_name: Optional[str] = None

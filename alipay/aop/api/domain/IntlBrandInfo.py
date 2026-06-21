#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PhotoInfo import PhotoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntlBrandInfo(AlipayModel):
    brand_description: Optional[str] = None
    brand_logo: Optional[PhotoInfo] = None
    brand_name: Optional[str] = None
    brand_version: Optional[str] = None
    cn_name: Optional[str] = None
    ext_info: Optional[str] = None
    id: Optional[str] = None
    label_names: Optional[str] = None
    master_photo: Optional[PhotoInfo] = None
    region: Optional[str] = None
    video_url: Optional[str] = None

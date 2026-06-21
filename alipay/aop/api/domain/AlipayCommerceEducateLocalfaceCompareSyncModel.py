#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateLocalfaceCompareSyncModel(AlipayModel):
    aes_cypher: Optional[str] = None
    alg_ver: Optional[str] = None
    auth_img: Optional[str] = None
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    ext_info: Optional[str] = None
    face_data_type: Optional[str] = None
    fuid: Optional[str] = None
    isv_name: Optional[str] = None
    organize_id: Optional[str] = None
    quality: Optional[str] = None
    rect: Optional[str] = None
    score: Optional[str] = None

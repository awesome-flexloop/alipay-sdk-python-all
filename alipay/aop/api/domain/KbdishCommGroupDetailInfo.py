#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCommGroupDetailInfo(AlipayModel):
    detail_desc: Optional[str] = None
    detail_id: Optional[str] = None
    detail_name: Optional[str] = None
    ext_info: Optional[str] = None
    image_id: Optional[str] = None
    out_detail_id: Optional[str] = None
    sort: Optional[str] = None

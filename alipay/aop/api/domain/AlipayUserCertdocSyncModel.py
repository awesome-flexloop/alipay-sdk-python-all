#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenCertPic import OpenCertPic
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertdocSyncModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    pic_list: Optional[List[OpenCertPic]] = None
    status: Optional[str] = None
    user_id: Optional[str] = None

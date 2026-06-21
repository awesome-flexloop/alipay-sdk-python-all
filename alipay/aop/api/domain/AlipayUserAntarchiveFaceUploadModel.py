#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ArchiveFaceExtInfo import ArchiveFaceExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntarchiveFaceUploadModel(AlipayModel):
    biz_scene: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[ArchiveFaceExtInfo] = None
    other_portrait_url: Optional[str] = None
    portrait_url: Optional[str] = None

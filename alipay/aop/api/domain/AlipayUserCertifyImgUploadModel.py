#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyImgUploadModel(AlipayModel):
    biz_from: Optional[str] = None
    biz_id: Optional[str] = None
    cert_type: Optional[str] = None
    content: Optional[str] = None
    image_type: Optional[str] = None
    storage_type: Optional[str] = None

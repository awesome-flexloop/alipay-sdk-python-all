#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageUploadurlGetModel(AlipayModel):
    assume_token: Optional[str] = None
    env: Optional[str] = None
    path: Optional[str] = None
    upload_method: Optional[str] = None

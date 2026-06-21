#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DownloadUrlRequest import DownloadUrlRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageDownloadurlGetModel(AlipayModel):
    assume_token: Optional[str] = None
    auth_key: Optional[str] = None
    env: Optional[str] = None
    file_list: Optional[List[DownloadUrlRequest]] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DspAppDownloadExtInfo import DspAppDownloadExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DspAppDownload(AlipayModel):
    app_download_ext_info: Optional[List[DspAppDownloadExtInfo]] = None
    app_version: Optional[str] = None
    download_url: Optional[str] = None
    package_name: Optional[str] = None
    platform: Optional[str] = None

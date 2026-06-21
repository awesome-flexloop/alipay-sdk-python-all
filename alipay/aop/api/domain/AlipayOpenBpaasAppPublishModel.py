#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBpaasAppPublishModel(AlipayModel):
    app_version: Optional[str] = None
    bpaas_app_id: Optional[str] = None
    change_log: Optional[str] = None
    file_digest: Optional[str] = None
    file_md_5: Optional[str] = None
    package_file_size: Optional[str] = None
    scm_download_url: Optional[str] = None

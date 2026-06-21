#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniVersionUploadModel(AlipayModel):
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    ext: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionTemplatedUploadModel(AlipayModel):
    app_origin: Optional[str] = None
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    ext: Optional[str] = None
    mini_app_id: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None

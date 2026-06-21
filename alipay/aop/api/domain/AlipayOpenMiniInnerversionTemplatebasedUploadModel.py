#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionTemplatebasedUploadModel(AlipayModel):
    app_version: Optional[str] = None
    build_extra_info: Optional[str] = None
    build_type: Optional[str] = None
    bundle_id: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    template_bundle_id: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None
    version_status: Optional[str] = None

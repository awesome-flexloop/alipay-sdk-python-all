#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionUploadstatusQueryModel(AlipayModel):
    build_package_id: Optional[str] = None
    build_version: Optional[str] = None
    bundle_id: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None

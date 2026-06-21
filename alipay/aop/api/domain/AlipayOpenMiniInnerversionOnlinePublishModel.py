#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionOnlinePublishModel(AlipayModel):
    app_origin: Optional[str] = None
    app_version: Optional[str] = None
    bundle_id: Optional[str] = None
    downgrade: Optional[str] = None
    mini_app_id: Optional[str] = None
    pid: Optional[str] = None
    release_type: Optional[str] = None

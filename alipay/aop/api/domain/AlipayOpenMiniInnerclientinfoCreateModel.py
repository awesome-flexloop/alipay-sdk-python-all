#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerclientinfoCreateModel(AlipayModel):
    bundle_id: Optional[str] = None
    bundle_name: Optional[str] = None
    bundle_prefix: Optional[str] = None
    inst_code: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSpecifiedChannelParamsPojo(AlipayModel):
    asset_type_code: Optional[str] = None
    inst_id: Optional[str] = None

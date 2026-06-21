#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryObArtifactListRequest(AlipayModel):
    use_type_str: Optional[str] = None
    version_tag_str: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdSelectTagValuesOpenRequest(AlipayModel):
    tag_id: Optional[str] = None
    tag_option_category_id: Optional[str] = None
    values: Optional[str] = None

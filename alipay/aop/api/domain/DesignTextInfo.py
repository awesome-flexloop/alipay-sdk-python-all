#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TextGroup import TextGroup
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DesignTextInfo(AlipayModel):
    design_id: Optional[str] = None
    text_group: Optional[TextGroup] = None

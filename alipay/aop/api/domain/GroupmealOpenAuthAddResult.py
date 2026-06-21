#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupmealOpenAuthAddResult(AlipayModel):
    add_openauth_result_status: Optional[str] = None

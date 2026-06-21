#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupmealOpenAuthCancelResult(AlipayModel):
    cancel_openauth_result_status: Optional[str] = None

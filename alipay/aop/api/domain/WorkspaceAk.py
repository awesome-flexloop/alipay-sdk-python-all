#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkspaceAk(AlipayModel):
    access_key_id: Optional[str] = None
    access_key_secret: Optional[str] = None

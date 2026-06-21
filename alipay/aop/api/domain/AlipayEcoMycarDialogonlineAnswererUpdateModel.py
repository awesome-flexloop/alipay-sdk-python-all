#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarDialogonlineAnswererUpdateModel(AlipayModel):
    answer_id: Optional[str] = None
    answer_status: Optional[str] = None

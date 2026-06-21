#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtDcguardCardofuserinfoQueryModel(AlipayModel):
    main_no: Optional[str] = None
    physical_no: Optional[str] = None
    section_no: Optional[str] = None

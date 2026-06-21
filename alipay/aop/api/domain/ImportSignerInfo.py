#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImportSignerInfo(AlipayModel):
    import_fail_message: Optional[str] = None
    import_status: Optional[str] = None
    signer_notice_message: Optional[str] = None
    staff_id: Optional[str] = None

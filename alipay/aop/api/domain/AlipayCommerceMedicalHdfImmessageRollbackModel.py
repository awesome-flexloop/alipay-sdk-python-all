#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfImmessageRollbackModel(AlipayModel):
    from_source_id: Optional[str] = None
    from_source_type: Optional[str] = None
    method_action: Optional[str] = None
    msg_id: Optional[str] = None
    need_distribute: Optional[str] = None
    to_source_id: Optional[str] = None
    to_source_type: Optional[str] = None
    user_id: Optional[str] = None

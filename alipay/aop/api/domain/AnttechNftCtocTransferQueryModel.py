#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocTransferQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    from_id_no: Optional[str] = None
    from_id_type: Optional[str] = None
    to_id_no: Optional[str] = None
    to_id_type: Optional[str] = None
    transfer_type: Optional[str] = None

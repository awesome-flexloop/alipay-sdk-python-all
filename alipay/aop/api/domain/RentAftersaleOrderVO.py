#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentAftersaleOperationRecordVO import RentAftersaleOperationRecordVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentAftersaleOrderVO(AlipayModel):
    aftersale_id: Optional[str] = None
    aftersale_status: Optional[str] = None
    aftersale_type: Optional[str] = None
    apply_time: Optional[str] = None
    finished: Optional[str] = None
    operation_records: Optional[List[RentAftersaleOperationRecordVO]] = None
    out_aftersale_id: Optional[str] = None
    source_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentAftersaleFundInfoVO import RentAftersaleFundInfoVO
from alipay.aop.api.domain.RentAftersaleMediaInfoVO import RentAftersaleMediaInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentAftersaleOperationRecordVO(AlipayModel):
    additional_description: Optional[str] = None
    additional_media_list: Optional[List[RentAftersaleMediaInfoVO]] = None
    fund_info: Optional[RentAftersaleFundInfoVO] = None
    next_operation_type_list: Optional[str] = None
    operation_deadline: Optional[str] = None
    operation_time: Optional[str] = None
    operation_type: Optional[str] = None
    reason_description: Optional[str] = None

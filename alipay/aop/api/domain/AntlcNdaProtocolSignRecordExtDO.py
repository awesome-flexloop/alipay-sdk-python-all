#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntlcNdaProtocolSignRecordExtDO(AlipayModel):
    antlc_certificate_key: Optional[str] = None
    expedite_status: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    instl_id: Optional[str] = None
    last_expedite_time: Optional[str] = None
    sign_mode: Optional[str] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
    signator_2088: Optional[str] = None
    signator_corp_id: Optional[str] = None
    signator_staff_id: Optional[str] = None
    signator_staff_name: Optional[str] = None
    signator_staff_union_id: Optional[str] = None
    signed_file_addr: Optional[str] = None
    tx_hash_code: Optional[str] = None

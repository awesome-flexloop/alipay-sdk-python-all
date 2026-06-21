#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreigtFlowSpdbBizSeqNo(AlipayModel):
    channel_seq_no: Optional[str] = None
    tran_seq_no: Optional[str] = None
    ylk_tran_seq_no: Optional[str] = None

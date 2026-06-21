#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpPatentInfo(AlipayModel):
    address: Optional[str] = None
    agent_person: Optional[str] = None
    application_day: Optional[str] = None
    application_number: Optional[str] = None
    fmsjmc: Optional[str] = None
    international_classification: Optional[str] = None
    inventor: Optional[str] = None
    jmggr: Optional[str] = None
    locarnofl: Optional[str] = None
    notice_date: Optional[str] = None
    patent_type: Optional[str] = None
    pctgbsj: Optional[str] = None
    pctjrgjjdr: Optional[str] = None
    pctsqsj: Optional[str] = None
    proposer: Optional[str] = None
    published_application_day: Optional[str] = None
    published_application_number: Optional[str] = None
    sdggr: Optional[str] = None
    sqggh: Optional[str] = None
    sqggr: Optional[str] = None
    summary: Optional[str] = None
    yxq: Optional[str] = None
    zldljg: Optional[str] = None
    zlqr: Optional[str] = None

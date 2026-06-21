#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossCsChannelQueryModel(AlipayModel):
    att: Optional[str] = None
    connectionrate: Optional[str] = None
    curragentsloggedin: Optional[str] = None
    curragenttalking: Optional[str] = None
    currentnotreadyagents: Optional[str] = None
    currentreadyagents: Optional[str] = None
    currnumberwaitingcalls: Optional[str] = None
    endkey: Optional[str] = None
    startkey: Optional[str] = None
    visitorinflow: Optional[str] = None
    visitorresponse: Optional[str] = None
    visitorresponsetransfer: Optional[str] = None
